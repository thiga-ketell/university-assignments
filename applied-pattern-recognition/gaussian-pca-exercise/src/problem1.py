
# ============================================================
# ファイル名: problem1.py
# 作成日: 2026-12-09
#
# 概要:
#   問題1について、各クラスの事前確率、平均ベクトル、
#   共分散行列を最尤推定により算出する。
#   さらに、正規分布の識別関数から決定境界を求め、
#   各クラスのパターンとともにグラフへ描画する。
#
# 実行方法:
#   pip install numpy matplotlib
#   python3 problem1.py
#
# 出力:
#   problem1_result.png
# ============================================================

import numpy as np
import matplotlib.pyplot as plt # type: ignore

# ------------------------------------------------------------
# パターンの定義
# ------------------------------------------------------------

# クラスω1（4個）
X1 = np.array([
    [-5, 1],
    [-1, 1],
    [-3, 0],
    [-3, 2]
])

# クラスω2（8個）
X2 = np.array([
    [1, 1],
    [5, 1],
    [3, 0],
    [3, 2],
    [3 - 2*np.sqrt(3), 1],
    [3 + 2*np.sqrt(3), 1],
    [3, 1 - np.sqrt(3)],
    [3, 1 + np.sqrt(3)]
])

# ------------------------------------------------------------
# 事前確率の算出
# ------------------------------------------------------------

N1 = len(X1)
N2 = len(X2)
N = N1 + N2

P1 = N1 / N
P2 = N2 / N

print("【事前確率】")
print("P(ω1):", P1)
print("P(ω2):", P2)

# ------------------------------------------------------------
# 平均ベクトルの算出
# ------------------------------------------------------------

mu1 = np.mean(X1, axis=0)
mu2 = np.mean(X2, axis=0)

print("\n【平均ベクトル】")
print("μ1 =", mu1)
print("μ2 =", mu2)

# ------------------------------------------------------------
# 共分散行列の算出（最尤推定）
# ------------------------------------------------------------

D1 = X1 - mu1
D2 = X2 - mu2

# 最尤推定なので分母は各クラスのパターン数
Sigma1 = (D1.T @ D1) / N1
Sigma2 = (D2.T @ D2) / N2

print("\n【共分散行列】")
print("Σ1 =")
print(Sigma1)

print("Σ2 =")
print(Sigma2)

# ------------------------------------------------------------
# 正規分布の識別関数
# ------------------------------------------------------------

# 共分散行列の行列式
det1 = np.linalg.det(Sigma1)
det2 = np.linalg.det(Sigma2)

# 共分散行列の逆行列
inv1 = np.linalg.inv(Sigma1)
inv2 = np.linalg.inv(Sigma2)

# 識別関数
def discriminant(X, P, mu, det, inv):
    D = X - mu
    quadratic = np.sum((D @ inv) * D, axis=-1)

    return (
        np.log(P)
        - 0.5 * np.log(det)
        - 0.5 * quadratic
    )

# ------------------------------------------------------------
# 決定境界の描画用データ
# ------------------------------------------------------------

# 描画範囲
x1_range = np.linspace(-20, 8, 500)
x2_range = np.linspace(-5, 7, 500)

# 2次元の座標格子を作成
XX1, XX2 = np.meshgrid(x1_range, x2_range)

# 各座標を2次元ベクトルとしてまとめる
grid = np.stack((XX1, XX2), axis=-1)

# 各クラスの識別関数を計算
G1 = discriminant(grid, P1, mu1, det1, inv1)
G2 = discriminant(grid, P2, mu2, det2, inv2)

# 識別関数の差
# G1 - G2 = 0 が決定境界
G_diff = G1 - G2

# ------------------------------------------------------------
# グラフの描画
# ------------------------------------------------------------

plt.figure(figsize=(9, 7))

# 決定境界
plt.contour(
    XX1,
    XX2,
    G_diff,
    levels=[0],
    colors="black",
    linewidths=2
)

# クラスω1のパターン
plt.scatter(
    X1[:, 0],
    X1[:, 1],
    color="blue",
    marker="o",
    s=70,
    label="Class ω1"
)

# クラスω2のパターン
plt.scatter(
    X2[:, 0],
    X2[:, 1],
    color="red",
    marker="x",
    s=70,
    label="Class ω2"
)

# 軸ラベル・タイトル
plt.xlabel("$x_1$")
plt.ylabel("$x_2$")
plt.title("Decision Boundary of Two Gaussian Classes")

# グリッドと凡例
plt.grid(True)
plt.legend()

# 縦横の縮尺を統一
plt.axis("equal")

# 表示範囲
plt.xlim(-20, 8)
plt.ylim(-5, 7)

# グラフを保存
plt.savefig("problem1_result.png", dpi=300, bbox_inches="tight")

# グラフを表示
plt.show()
