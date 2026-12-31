#pragma once
#include <QByteArray>
#include <QString>
#include <algorithm>
#include <cstring>
#ifdef Q_OS_WIN
#include <qt_windows.h>
#endif

class Direct {
#ifdef Q_OS_WIN
    HANDLE mapping=nullptr, mutex=nullptr;
    const char *data=nullptr;
    QString name;
    static constexpr qint64 capacity=1<<21;
#endif
public:
    Direct(const Direct &) = delete;
    Direct &operator=(const Direct &) = delete;
    explicit Direct(QString folder, bool requested=false) {
#ifdef Q_OS_WIN
        auto prefix=qEnvironmentVariable(requested?"LT_REQUESTS":"LT_DIRECT");
        if(!prefix.isEmpty() && !folder.isEmpty()) name=prefix+folder;
#endif
    }
    ~Direct(){
#ifdef Q_OS_WIN
        if(data)UnmapViewOfFile(data);
        if(mapping)CloseHandle(mapping);
        if(mutex)CloseHandle(mutex);
#endif
    }
    bool read(qint64 offset,QByteArray &bytes) {
#ifdef Q_OS_WIN
        if(name.isEmpty())return false;
        if(!mutex)mutex=OpenMutexW(SYNCHRONIZE|MUTEX_MODIFY_STATE,FALSE,(name+"-lock").toStdWString().c_str());
        if(!mutex)return false;
        if(!mapping)mapping=OpenFileMappingW(FILE_MAP_READ,FALSE,name.toStdWString().c_str());
        if(!mapping)return false;
        if(!data)data=static_cast<const char*>(MapViewOfFile(mapping,FILE_MAP_READ,0,0,capacity+16));
        if(!data)return false;
        auto result=WaitForSingleObject(mutex,0);
        if(result!=WAIT_OBJECT_0){
            if(result==WAIT_ABANDONED){ReleaseMutex(mutex);name.clear();return false;}
            return result == WAIT_TIMEOUT;
        }
        qint64 floor,end;
        memcpy(&floor,data,8);memcpy(&end,data+8,8);
        const bool valid=floor>=0 && floor<=offset && offset<=end && end-offset<=capacity;
        if(valid && offset<end){
            auto pos=offset%capacity, n=std::min(end-offset,capacity-pos);
            bytes.append(data+16+pos,n);
            bytes.append(data+16,end-offset-n);
        }
        ReleaseMutex(mutex);
        return valid;
#else
        return false;
#endif
    }
};
