import os
import snowflake.connector

CONFIG_DEFAULT = os.path.join(os.path.dirname(__file__), 'config.properties')

def load_config(path=CONFIG_DEFAULT):
    config = {}
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#') or '=' not in line:
                continue
            k, v = line.split('=', 1)
            config[k.strip()] = v.strip()
    return config

def get_connection(config_path=CONFIG_DEFAULT):
    cfg = load_config(config_path)
    # Required fields
    required = ['user', 'password', 'account']
    missing = [k for k in required if k not in cfg or not cfg[k] or cfg[k].startswith('<')]
    if missing:
        raise ValueError(f"Missing or placeholder credentials in {config_path}: {', '.join(missing)}")

    conn = snowflake.connector.connect(
        user=cfg.get('user'),
        password=cfg.get('password'),
        account=cfg.get('account'),
        warehouse=cfg.get('warehouse') or None,
        database=cfg.get('database') or None,
        schema=cfg.get('schema') or None,
        role=cfg.get('role') or None,
    )
    return conn

if __name__ == '__main__':
    try:
        c = get_connection()
        print('Connected:', type(c))
        c.close()
    except Exception as e:
        print('Connection failed:', e)
