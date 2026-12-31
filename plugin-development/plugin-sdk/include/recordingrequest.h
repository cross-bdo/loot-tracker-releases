#pragma once

#include <QString>
#include <QRandomGenerator>
#ifdef Q_OS_WIN
#include <qt_windows.h>
#endif

// Keep this on the plugin's owner object, not its temporary QML page. During
// a request, call poll() every 300 ms even while another page is visible.
class RecordingRequest {
public:
    enum Status { Pending = 0, Active = 1, Error = 2 };

    explicit RecordingRequest(const QString &pluginId) {
#ifdef Q_OS_WIN
        const auto prefix = qEnvironmentVariable("LT_REQUESTS");
        if (prefix.isEmpty() || pluginId.isEmpty()) return;
        const DWORD access = FILE_MAP_WRITE | FILE_MAP_READ;
        mapping = OpenFileMappingW(access, FALSE, (prefix + pluginId).toStdWString().c_str());
        if (mapping)
            words = static_cast<volatile LONG *>(MapViewOfFile(mapping, access, 0, 0, 32));
#else
        Q_UNUSED(pluginId)
#endif
    }

    RecordingRequest(const RecordingRequest &) = delete;
    RecordingRequest &operator=(const RecordingRequest &) = delete;
    ~RecordingRequest() {
        stop();
#ifdef Q_OS_WIN
        if (words) UnmapViewOfFile(const_cast<LONG *>(words));
        if (mapping) CloseHandle(mapping);
#endif
    }

    bool available() const {
#ifdef Q_OS_WIN
        return words != nullptr;
#else
        return false;
#endif
    }

    quint32 session() const { return id; }

    void start() {
#ifdef Q_OS_WIN
        if (!words || id) return;
        const auto previous = read(Acknowledged);
        do { id = QRandomGenerator::system()->generate(); } while (!id || id == previous);
        started = GetTickCount();
        InterlockedExchange(words + Heartbeat, LONG(started));
        InterlockedExchange(words + Requested, LONG(id));
#endif
    }

    void setSaving(bool on) {
#ifdef Q_OS_WIN
        if(id && read(Requested)==id)InterlockedExchange(words+SaveRequest,on?LONG(id):0);
#else
        Q_UNUSED(on)
#endif
    }
    bool saving() const {
#ifdef Q_OS_WIN
        return id && read(Saving)==id;
#else
        return false;
#endif
    }
    bool saveFailed() const {
#ifdef Q_OS_WIN
        return id && read(SaveFailed)==id;
#else
        return false;
#endif
    }
    void stop() {
#ifdef Q_OS_WIN
        if (id) InterlockedCompareExchange(words + Requested, 0, LONG(id));
#endif
        id = 0;
    }

    int poll() {
#ifdef Q_OS_WIN
        if (!words) return Error;
        if (!id) return Pending;
        const quint32 now = GetTickCount();
        if (read(Requested) != id || now - read(Heartbeat) >= timeout) return fail();
        InterlockedExchange(words + Heartbeat, LONG(now));
        const auto state = read(ControllerState);
        const auto tick = read(ControllerTick);
        // Unsigned elapsed time also handles the 49-day GetTickCount wrap.
        if (read(Acknowledged) != id || quint32(GetTickCount()) - tick >= timeout)
            return now - started >= timeout ? fail() : Pending;
        if (state == Active) return Active;
        if (state == Pending && now - started < timeout) return Pending;
        return fail();
#else
        return Error;
#endif
    }

private:
    quint32 id = 0;
#ifdef Q_OS_WIN
    enum Field { Requested, Heartbeat, Acknowledged, ControllerState, ControllerTick,
                 SaveRequest, Saving, SaveFailed };
    static constexpr quint32 timeout = 5000;
    HANDLE mapping = nullptr;
    volatile LONG *words = nullptr;
    quint32 started = 0;
    quint32 read(Field index) const { return quint32(InterlockedCompareExchange(words + index, 0, 0)); }
    int fail() { stop(); return Error; }
#endif
};
