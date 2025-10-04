import turtle
import json

def load_geojson(filename):
    with open(filename, encoding="utf-8") as f:
        return json.load(f)

def draw_polygon_3d(t, coords, fillcolor="#cc0000", depth=4):
    for d in range(depth, 0, -1):
        t.penup()
        first_point = coords[0]
        t.goto(first_point[0] + d * 0.05, first_point[1] - d * 0.05)  # dịch xuống–phải
        t.pendown()
        t.fillcolor("gray")  
        t.begin_fill()
        for point in coords[1:]:
            t.goto(point[0] + d * 0.05, point[1] - d * 0.05)
        t.goto(first_point[0] + d * 0.05, first_point[1] - d * 0.05)
        t.end_fill()

    t.penup()
    first_point = coords[0]
    t.goto(first_point[0], first_point[1])
    t.pendown()
    t.fillcolor(fillcolor)
    t.pencolor("black")  
    t.begin_fill()
    for point in coords[1:]:
        t.goto(point[0], point[1])
    t.goto(first_point[0], first_point[1])
    t.end_fill()

def draw_map_adm0(t, geojson_data):
    features = geojson_data["features"]
    for feature in features:
        geometry = feature["geometry"]
        if geometry["type"] == "Polygon":
            for polygon in geometry["coordinates"]:
                draw_polygon_3d(t, polygon)
        elif geometry["type"] == "MultiPolygon":
            for multi in geometry["coordinates"]:
                for polygon in multi:
                    draw_polygon_3d(t, polygon)

def draw_island_labels(t):
    t.penup()
    t.goto(112.3, 16.5)
    t.dot(20, "yellow")
    t.color("red")
    t.write("Quần Đảo Hoàng Sa", font=("Arial", 14, "bold"), align="center")

    t.goto(114.0, 9.5)
    t.dot(20, "yellow")
    t.color("red")
    t.write("Quần Đảo Trường Sa", font=("Arial", 14, "bold"), align="center")

adm0 = load_geojson("geoBoundaries-VNM-ADM0_simplified.geojson")

screen = turtle.Screen()
screen.title("Bản đồ Việt Nam - ADM0 + Hiệu ứng 3D")
screen.bgcolor("white")
screen.setup(width=900, height=900)
screen.setworldcoordinates(99, 4, 117, 26)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

draw_map_adm0(t, adm0)
draw_island_labels(t)

turtle.done()
