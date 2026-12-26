def test_netatalk_package_installed(host):
    pkg = host.package("netatalk")
    assert pkg.is_installed


def test_netatalk_service_running(host):
    service = host.service("netatalk")
    assert service.is_enabled
    assert service.is_running


def test_afp_user_exists(host):
    user = host.user("afptest")
    assert user.exists
    assert user.shell == "/usr/sbin/nologin"


def test_afp_share_directory(host):
    share = host.file("/srv/afp")
    assert share.is_directory
    assert share.user == "afptest"
    assert share.group == "afptest"
    assert share.mode == 0o755


def test_afp_conf_exists(host):
    conf = host.file("/etc/netatalk/afp.conf")
    assert conf.exists
    assert conf.user == "root"
    assert conf.group == "root"
    assert conf.mode == 0o644
    assert conf.contains("^path = /srv/afp$")
    assert conf.contains("^valid users = afptest$")


def test_afp_port_is_listening(host):
    socket = host.socket("tcp://548")
    assert socket.is_listening, "The port 548 should be listening"
