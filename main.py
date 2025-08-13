import pandas as pd
import geopandas as gpd


def main():
    # excel data load
    df = pd.read_excel('./data/주정차위반단속 CCTV 현황.xls', sheet_name='다운받은 excel')

    # x,y 좌표(raw) 추출
    df['x_raw'] = df['형상'].apply(lambda x: x.split(' ')[1].replace('(', ''))
    df['y_raw'] = df['형상'].apply(lambda x: x.split(' ')[2].replace(')', ''))

    # GeoDataFrame 생성 및 좌표계 변환
    gdf = gpd.GeoDataFrame(df, geometry=gpd.points_from_xy(df.x_raw, df.y_raw), crs='EPSG:5179')
    gdf = gdf.to_crs('EPSG:4326')
    gdf['X좌표'] = gdf.geometry.y
    gdf['Y좌표'] = gdf.geometry.x

    # 결과 출력
    print(gdf[['X좌표', 'Y좌표']].head())

    # 결과를 GeoDataFrame으로 저장 (선택 사항)
    df = pd.DataFrame(gdf)
    df.drop(['형상', 'x_raw', 'y_raw', 'geometry'], axis=1, inplace=True)
    df.to_excel('./data/cctv_locations.xlsx', index=False)

if __name__ == "__main__":
    main()
