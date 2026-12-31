#pragma once
#include <QtPlugin>
#include <QVariantMap>
class QQmlEngine;

// Only load trusted in-process modules. This interface is not a sandbox.
class DashboardPlugin {
public:
    virtual ~DashboardPlugin() = default;
    virtual QVariantMap registerPage(QQmlEngine &engine, const QString &profile) = 0;
};

#define DashboardPlugin_iid "org.loottracker.DashboardPlugin/1.0"
Q_DECLARE_INTERFACE(DashboardPlugin, DashboardPlugin_iid)

// Optional. Qt registers compiled resources when the module loads. The host can
// retire those paths after destroying this plugin's page and engine while the
// module stays loaded. Repeating the current state must have no effect.
class DashboardResources {
public:
    virtual ~DashboardResources() = default;
    virtual void setResourcesActive(bool active) = 0;
};

#define DashboardResources_iid "org.loottracker.DashboardResources/1.0"
Q_DECLARE_INTERFACE(DashboardResources, DashboardResources_iid)
