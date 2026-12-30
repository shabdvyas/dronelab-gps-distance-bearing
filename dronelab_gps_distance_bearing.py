"""GPS distance, bearing and destination calculations."""
import math
R=6371008.8

def to_dms(deg):
    sign="-" if deg<0 else ""; deg=abs(deg)
    d=int(deg); m=int((deg-d)*60); s=((deg-d)*60-m)*60
    return f"{sign}{d}°{m:02d}'{s:05.2f}\""

def distance_m(a,b):
    lat1,lon1=map(math.radians,a); lat2,lon2=map(math.radians,b)
    h=math.sin((lat2-lat1)/2)**2+math.cos(lat1)*math.cos(lat2)*math.sin((lon2-lon1)/2)**2
    return 2*R*math.asin(math.sqrt(h))

def bearing(a,b):
    lat1,lon1=map(math.radians,a); lat2,lon2=map(math.radians,b)
    x=math.sin(lon2-lon1)*math.cos(lat2)
    y=math.cos(lat1)*math.sin(lat2)-math.sin(lat1)*math.cos(lat2)*math.cos(lon2-lon1)
    return (math.degrees(math.atan2(x,y))+360)%360

def destination(a, brg_deg, dist_m):
    lat1,lon1=map(math.radians,a); brg=math.radians(brg_deg); d=dist_m/R
    lat2=math.asin(math.sin(lat1)*math.cos(d)+math.cos(lat1)*math.sin(d)*math.cos(brg))
    lon2=lon1+math.atan2(math.sin(brg)*math.sin(d)*math.cos(lat1),
                         math.cos(d)-math.sin(lat1)*math.sin(lat2))
    return math.degrees(lat2), (math.degrees(lon2)+540)%360-180

def main():
    sagwara=(23.5859,73.7125); udaipur=(24.5854,73.7125); dungarpur=(23.8417,73.7147)
    print("DroneLab GPS Distance & Bearing Tool"); print("="*60)
    for name,p in [("Sagwara",sagwara),("Dungarpur",dungarpur),("Udaipur",udaipur)]:
        print(f"{name:<10} {p[0]:.4f}, {p[1]:.4f}  =  {to_dms(p[0])} N, {to_dms(p[1])} E")
    for a,b,na,nb in [(sagwara,dungarpur,"Sagwara","Dungarpur"),(sagwara,udaipur,"Sagwara","Udaipur")]:
        d=distance_m(a,b)
        print(f"\n{na} -> {nb}: {d/1000:.1f} km ({d/1852:.1f} NM), bearing {bearing(a,b):.1f}°, "
              f"return {bearing(b,a):.1f}°")
    dest=destination(sagwara,45,5000)
    print(f"\n5 km NE of Sagwara: {dest[0]:.5f}, {dest[1]:.5f} (check {distance_m(sagwara,dest):.0f} m)")

if __name__ == "__main__":
    main()
