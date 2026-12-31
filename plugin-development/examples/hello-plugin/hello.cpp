#include "dashboardplugin.h"
#include <QObject>
#include <QUrl>

class HelloPlugin final : public QObject, public DashboardPlugin {
    Q_OBJECT
    Q_PLUGIN_METADATA(IID DashboardPlugin_iid)
    Q_INTERFACES(DashboardPlugin)

public:
    QVariantMap registerPage(QQmlEngine &, const QString &) override {
        return {{"name", tr("Hello")},
                {"source", QUrl("qrc:/plugins/hello-plugin/Hello.qml")}};
    }
};

#include "hello.moc"
