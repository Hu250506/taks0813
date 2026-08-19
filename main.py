import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "Malgun Gothic"   # 맑은고딕 폰트 ( 한글 안 깨지도록
plt.rcParams["axes.unicode_minus"] = False   # 마이너스 안 깨지도록

round_  = ["1회", "2회", "3회", "4회", "5회", "6회"]
class_a = [62, 70, 68, 75, 82, 88]   # A반
class_b = [55, 64, 72, 70, 78, 85]   # B반

arr_class_a=np.array(class_a)
arr_class_b=np.array(class_b)

np_total_list = [class_a, class_b]
avg_classes = (arr_class_a+arr_class_b)/2


x, y= np.where(np_total_list == np.max(np_total_list))
x = x[0]
y = y[0]
print(np_total_list[x][y])


fig , ax = plt.subplots(figsize=(10,10))
ax.set_title((f"회차별 평균 점수 추이, 전체 평균은 {round(np.mean(np_total_list), 1)}점"), fontsize=24)
ax.set_xlabel("회차", fontweight="bold", fontsize="17")
ax.set_ylabel("점수", fontweight="bold", fontsize="16")
ax.grid(alpha = 0.4,color='r', linestyle='--', linewidth=1)

ax.plot(round_, class_a, marker="*", markersize=10, color="black", linewidth="1", alpha=0.5, label="a반 점수")
ax.plot(round_, class_b, marker="o", markersize=10, color="red", linewidth="1", label="b반 점수")
ax.plot(round_, avg_classes, marker="^", markersize=10, color="green", linewidth="1", label="두 반 평균",alpha=0.3)
ax.legend()

ax.set_ylim(0, 100)
ax.annotate(f"최고 점수: {np_total_list[x][y]}", xy=(y,np_total_list[x][y]), xytext=(y-1, np_total_list[x][y]+7), arrowprops=dict(arrowstyle="->", color="black"),fontsize=13)

plt.show()


