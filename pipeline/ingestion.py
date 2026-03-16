from sqlalchemy import create_engine
import pandas as pd
engine = create_engine('postgresql+psycopg://postgres:postgres@postgres:5432/postgres')


trips=pd.read_parquet('https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2025-11.parquet')

zones_iter=pd.read_csv('https://github.com/DataTalksClub/nyc-tlc-data/releases/download/misc/taxi_zone_lookup.csv',
        dtype={'LocationID': 'int64', 'Borough': 'object', 'Zone': 'object', 'service_zone': 'object'},
        iterator=True, chunksize=10000

)


first_chunk_zones = next(zones_iter)
first_chunk_zones.head(0).to_sql(name='zones', con=engine, if_exists='replace')

trips.to_sql(name='trips', con=engine, if_exists='append')

for df_chunk in zones_iter:

    df_chunk.to_sql(name='zones', con=engine, if_exists='append')






