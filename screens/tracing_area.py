from kivy.uix.widget import Widget 
from kivy.properties import ListProperty 
from kivy.graphics import Color, Line 
import math

class TracingArea(Widget):
    user_points = ListProperty([])

    # Allowed touch area (relative to widget size)
    touch_zone_xmin = 0.1
    touch_zone_xmax = 0.9
    touch_zone_ymin = 0.1
    touch_zone_ymax = 0.9

    # Scribble detection parameters
    min_displacement_ratio = 2.0
    min_total_distance = 100
    default_max_total_distance = 1200
    max_total_distance = default_max_total_distance

    def set_max_distance_for_shape(self, letter):
        """Set per-shape max_total_distance before tracing begins."""
        self.default_max_total_distance = 1500

        if letter in ["W","M","N","X"]:
            self.max_total_distance = 2000
        else:
            self.max_total_distance = self.default_max_total_distance
        print(f"[SET MAX] Letter: {letter}, Max: {self.max_total_distance}")


    def reset_max_distance(self):
        """Reset after each letter is done."""
        self.max_total_distance = self.default_max_total_distance

    def touch_in_zone(self, touch):
        x_min = self.x + self.width * self.touch_zone_xmin
        x_max = self.x + self.width * self.touch_zone_xmax
        y_min = self.y + self.height * self.touch_zone_ymin
        y_max = self.y + self.height * self.touch_zone_ymax
        return x_min <= touch.x <= x_max and y_min <= touch.y <= y_max

    def on_touch_down(self, touch):
        if not self.touch_in_zone(touch):
            return False
        with self.canvas:
            Color(1, 1, 1, 1)
            touch.ud['line'] = Line(points=(touch.x, touch.y), width=18)
        self.user_points = [(touch.x, touch.y)]
        return True

    def on_touch_move(self, touch):
        if 'line' not in touch.ud:
            return False
        if not self.touch_in_zone(touch):
            return False
        touch.ud['line'].points += [touch.x, touch.y]
        self.user_points.append((touch.x, touch.y))
        return True

    def clear_canvas(self):
        self.canvas.clear()
        self.user_points = []

    def get_drawn_point_count(self):
        return len(self.user_points)

    def is_scribble(self):
        if len(self.user_points) < 10:
            return True

        total_dist = sum(
            math.hypot(self.user_points[i][0] - self.user_points[i - 1][0],
                       self.user_points[i][1] - self.user_points[i - 1][1])
            for i in range(1, len(self.user_points))
        )

        displacement = math.hypot(
            self.user_points[-1][0] - self.user_points[0][0],
            self.user_points[-1][1] - self.user_points[0][1]
        )

        ratio = total_dist / (displacement + 1e-5)

        print(f"[SCRIBBLE CHECK] Total: {total_dist:.2f}, Max Allowed: {self.max_total_distance}, Ratio: {ratio:.2f}")

        if total_dist < self.min_total_distance and ratio < self.min_displacement_ratio:
            return True
        if total_dist > self.max_total_distance:
            return True
        return False
