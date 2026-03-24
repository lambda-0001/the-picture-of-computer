from OpenGL.GL import *
from BaseOpenGL import BaseOpenGL


class MyDraw_21(BaseOpenGL):


    def __init__(self):
        super().__init__(window_title="MyDraw - Lines, Circles and Ellipses")


        self.line_x1 = 0
        self.line_y1 = 0
        self.line_x2 = 0
        self.line_y2 = 0
        self.line_R = 1.0
        self.line_G = 0.0
        self.line_B = 0.0


        self.circle_x = 0
        self.circle_y = 0
        self.circle_radius = 0
        self.circle_R = 0.0
        self.circle_G = 1.0
        self.circle_B = 0.0


        self.ellipse_x = 0
        self.ellipse_y = 0
        self.ellipse_a = 0
        self.ellipse_b = 0
        self.ellipse_R = 0.0
        self.ellipse_G = 0.0
        self.ellipse_B = 1.0

    def drawInfor(self):

        self._draw_line()


        self._draw_circle()


        self._draw_ellipse()

        super().drawInfor()

    def _draw_line(self):

        dx = abs(self.line_x2 - self.line_x1)
        dy = abs(self.line_y2 - self.line_y1)
        x, y = self.line_x1, self.line_y1
        sx = -1 if self.line_x1 > self.line_x2 else 1
        sy = -1 if self.line_y1 > self.line_y2 else 1

        if dx > dy:
            err = dx / 2.0
            while x != self.line_x2:
                self._set_pixel(x, y, self.line_R, self.line_G, self.line_B)
                err -= dy
                if err < 0:
                    y += sy
                    err += dx
                x += sx
        else:
            err = dy / 2.0
            while y != self.line_y2:
                self._set_pixel(x, y, self.line_R, self.line_G, self.line_B)
                err -= dx
                if err < 0:
                    x += sx
                    err += dy
                y += sy
        self._set_pixel(x, y, self.line_R, self.line_G, self.line_B)

    def _draw_circle(self):

        x = 0
        y = self.circle_radius
        d = 1 - self.circle_radius

        while x <= y:
            self._set_pixel(self.circle_x + x, self.circle_y + y, self.circle_R, self.circle_G, self.circle_B)
            self._set_pixel(self.circle_x - x, self.circle_y + y, self.circle_R, self.circle_G, self.circle_B)
            self._set_pixel(self.circle_x + x, self.circle_y - y, self.circle_R, self.circle_G, self.circle_B)
            self._set_pixel(self.circle_x - x, self.circle_y - y, self.circle_R, self.circle_G, self.circle_B)
            self._set_pixel(self.circle_x + y, self.circle_y + x, self.circle_R, self.circle_G, self.circle_B)
            self._set_pixel(self.circle_x - y, self.circle_y + x, self.circle_R, self.circle_G, self.circle_B)
            self._set_pixel(self.circle_x + y, self.circle_y - x, self.circle_R, self.circle_G, self.circle_B)
            self._set_pixel(self.circle_x - y, self.circle_y - x, self.circle_R, self.circle_G, self.circle_B)

            if d < 0:
                d += 2 * x + 3
            else:
                d += 2 * (x - y) + 5
                y -= 1
            x += 1

    def _draw_ellipse(self):

        x = 0
        y = self.ellipse_b
        a_sq = self.ellipse_a * self.ellipse_a
        b_sq = self.ellipse_b * self.ellipse_b
        d = b_sq - a_sq * self.ellipse_b + 0.25 * a_sq

        while b_sq * (x + 1) < a_sq * (y - 0.5):
            self._set_ellipse_pixels(x, y)
            if d < 0:
                d += b_sq * (2 * x + 3)
            else:
                d += b_sq * (2 * x + 3) + a_sq * (-2 * y + 2)
                y -= 1
            x += 1

        d = b_sq * (x + 0.5) * (x + 0.5) + a_sq * (y - 1) * (y - 1) - a_sq * b_sq
        while y >= 0:
            self._set_ellipse_pixels(x, y)
            if d > 0:
                d += a_sq * (-2 * y + 3)
            else:
                d += b_sq * (2 * x + 2) + a_sq * (-2 * y + 3)
                x += 1
            y -= 1

    def _set_ellipse_pixels(self, x, y):
        """Helper method to set pixels for ellipse drawing."""
        self._set_pixel(self.ellipse_x + x, self.ellipse_y + y, self.ellipse_R, self.ellipse_G, self.ellipse_B)
        self._set_pixel(self.ellipse_x - x, self.ellipse_y + y, self.ellipse_R, self.ellipse_G, self.ellipse_B)
        self._set_pixel(self.ellipse_x + x, self.ellipse_y - y, self.ellipse_R, self.ellipse_G, self.ellipse_B)
        self._set_pixel(self.ellipse_x - x, self.ellipse_y - y, self.ellipse_R, self.ellipse_G, self.ellipse_B)

    def _set_pixel(self, x, y, r, g, b):

        glColor3f(r, g, b)
        glBegin(GL_POINTS)
        glVertex2i(int(round(x)), int(round(y)))
        glEnd()

    def setLineParams(self, x1, y1, x2, y2, R=1.0, G=0.0, B=0.0):

        self.line_x1 = x1
        self.line_y1 = y1
        self.line_x2 = x2
        self.line_y2 = y2
        self.line_R = R
        self.line_G = G
        self.line_B = B

    def setCircleParams(self, x, y, radius, R=0.0, G=1.0, B=0.0):

        self.circle_x = x
        self.circle_y = y
        self.circle_radius = radius
        self.circle_R = R
        self.circle_G = G
        self.circle_B = B

    def setEllipseParams(self, x, y, a, b, R=0.0, G=0.0, B=1.0):

        self.ellipse_x = x
        self.ellipse_y = y
        self.ellipse_a = a
        self.ellipse_b = b
        self.ellipse_R = R
        self.ellipse_G = G
        self.ellipse_B = B

    def run(self):

        self.main_window()


if __name__ == '__main__':
    drawer = MyDraw_21()  # 把 MyDraw_00 改成 MyDraw_46

    drawer.setLineParams(100, 100, 300, 300)
    drawer.setCircleParams(400, 300, 100)
    drawer.setEllipseParams(200, 400, 150, 80)

    drawer.run()