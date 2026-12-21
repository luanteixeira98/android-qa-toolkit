from android_e2e import logs
from android_e2e.logs import classificar_logcat


def test_classify_android_crash_and_anr():
    result = classificar_logcat("""I/ActivityManager: Start proc
E/AndroidRuntime: FATAL EXCEPTION: main
E/ActivityManager: ANR in com.example.app
Fatal signal 11 (SIGSEGV)
""")
    assert result["line_count"] == 4
    assert result["error_categories"]["fatal_exception"] == 1
    assert result["error_categories"]["anr"] == 1
    assert result["error_categories"]["native_crash"] == 1
    assert result["error_categories"]["android_runtime"] == 1


def test_coleta_inclui_buffers_de_anr_e_crash(monkeypatch, tmp_path):
    chamadas = []
    monkeypatch.setattr(logs, "adb", lambda args, **kw: chamadas.append(args) or "")
    logs.coletar_logcat(tmp_path / "log.txt", "serial-1")
    assert chamadas[0][chamadas[0].index("-b") + 1] == "main,system,crash"
