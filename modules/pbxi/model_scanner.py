from modules.dax.dax_runner_local import run_dax

def scan_model(port):

    tables=run_dax(
        port,
        "SELECT * FROM $SYSTEM.TMSCHEMA_TABLES"
    )

    measures=run_dax(
        port,
        "SELECT * FROM $SYSTEM.TMSCHEMA_MEASURES"
    )

    relationships=run_dax(
        port,
        "SELECT * FROM $SYSTEM.TMSCHEMA_RELATIONSHIPS"
    )

    return {
        "tables":tables,
        "measures":measures,
        "relationships":relationships
    }