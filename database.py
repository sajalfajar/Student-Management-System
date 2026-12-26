import oracledb

oracledb.init_oracle_client(
    lib_dir=r"C:\oraclexe\app\oracle\product\11.2.0\server\bin"
)

def get_connection():
    connection = oracledb.connect(
        user="STUDENT_MGMT",
        password="Student123",
        dsn=oracledb.makedsn(
            "localhost",
            1521,
            sid="XE"
        )
    )

    return connection