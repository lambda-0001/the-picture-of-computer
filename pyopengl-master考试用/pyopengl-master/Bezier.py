import numpy as np

def get_3Bezier(p0,p1,p2,p3,t):
    """得到三阶贝塞尔曲线

    Args:
        p0 (array): 控制点1， 三维点
        p1 (array): 控制点2， 三维点
        p2 (array): 控制点3， 三维点
        p3 (array): 控制点4， 三维点
        t (_type_): 参数值

    Returns:
        _type_: _description_
    """
    a0=(1-t)**3
    a1=3*t*(1-t)**2
    a2=3*(1-t)*t**2
    a3=t**3
    x=a0*p0[0]+a1*p1[0]+a2*p2[0]+a3*p3[0]
    y=a0*p0[1]+a1*p1[1]+a2*p2[1]+a3*p3[1]
    z=a0*p0[2]+a1*p1[2]+a2*p2[2]+a3*p3[2]
    return (x,y,z)
def get_2Bezier(p0,p1,p2,t):
    """二阶贝塞尔曲线

    Args:
        p0 (array): 控制点1， 三维点
        p1 (array): 控制点2， 三维点
        p2 (array): 控制点3， 三维点
        t (_type_): 参数值
    """
    a0=(1-t)**2
    a1=2*t*(1-t)
    a2=t**2
    x=a0*p0[0]+a1*p1[0]+a2*p2[0]
    y=a0*p0[1]+a1*p1[1]+a2*p2[1]
    z=a0*p0[2]+a1*p1[2]+a2*p2[2]
    return (x,y,z)
def yield_3Bezier(p0,p1,p2,p3,num=100):
    """产生贝3阶塞尔曲线所有点

    Args:
        p0 (_type_): _description_
        p1 (_type_): _description_
        p2 (_type_): _description_
        p3 (_type_): _description_
        num (float, optional):产生多少个数据点
    """
    for t in np.linspace(0,1,num):
        #就像一般情况那样调用，但不是一次性产生所有点，是每循环一次产生一个点
        yield get_3Bezier(p0,p1,p2,p3,t)
def yield_2Bezier(p0,p1,p2,num=100):
    """产生贝2阶塞尔曲线所有点

    Args:
        p0 (_type_): _description_
        p1 (_type_): _description_
        p2 (_type_): _description_
        num (int, optional): _description_. Defaults to 100.
    """
    for t in np.linspace(0,1,num):
        yield get_2Bezier(p0,p1,p2,t)
        
if __name__ == "__main__":
    control_points = [(40, 20, 0), (50, 130, 0), (120, 150, 0), (245, 30, 0)]
    temp = yield_3Bezier(
        control_points[0], control_points[1], control_points[2], control_points[3], 10
    )
    #如果直接打印temp不能得到所有点
    for p in temp:
        print(p)
    #两个曲线的链接，注意链接时最后两个点在第二条曲线的位置
    temp2=yield_2Bezier(control_points[3], control_points[3], (30,60,0), 10)
    for p in temp2:
        print(p)
