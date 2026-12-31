import QtQuick
import QtQuick.Controls

Item {
    id: page
    property int count: 0

    Column {
        anchors.centerIn: parent
        spacing: 12
        Label {
            anchors.horizontalCenter: parent.horizontalCenter
            text: qsTr("Hello, Loot Tracker!")
            font.pixelSize: 22
        }
        Button {
            anchors.horizontalCenter: parent.horizontalCenter
            text: qsTr("Clicks: %1").arg(page.count)
            onClicked: page.count++
        }
    }
}
