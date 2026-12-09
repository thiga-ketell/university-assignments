
# ============================================================
# ファイル名: problem2.py
# 作成日: 2026-12-09
#
# 概要:
#   問題2の体積不変の正規化およびKL展開を行う。
#   正規化後の2次元特徴空間にKL展開による1次元軸を設け、
#   各パターンの射影過程を可視化する。
#
# 処理内容:
#   1. 標本平均の計算
#   2. 標本分散（分母 N-1）の計算
#   3. 体積不変の正規化行列 A の算出
#   4. 正規化後のパターンの算出
#   5. 経験共分散行列（分母 N）の算出
#   6. 固有値・固有ベクトルの算出
#   7. 最大固有値に対応する固有ベクトルの選択
#   8. 1次元特徴空間への変換
#   9. 2次元特徴空間上で射影過程を描画
#
# 必要ライブラリ:
#   numpy
#   matplotlib
#
# インストール:
#   pip install numpy matplotlib
#
# 実行コマンド:
#   python3 problem2.py
#
# 出力:
#   problem2_projection.png
# ============================================================

import numpy as np
import matplotlib.pyplot as plt # type: ignore


# ============================================================
# 1. 入力データ
# ============================================================

X = np.array([
    [2, 8],
    [2, 4],
    [6, 4],
    [6, 0]
], dtype=float)

N = len(X)


# ============================================================
# 2. 標本平均
# ============================================================

mean = np.mean(X, axis=0)

print("========== 標本平均 ==========")
print(mean)


# ============================================================
# 3. 体積不変の正規化行列 A
# ============================================================

# 平均を引いたデータ
X_centered = X - mean

# 標本分散（分母 N-1）
sample_variance = np.sum(X_centered ** 2, axis=0) / (N - 1)

s1_squared = sample_variance[0]
s2_squared = sample_variance[1]

# 変換後の分散を等しくし、det(A)=1 とする
a1 = (s2_squared / s1_squared) ** 0.25
a2 = 1.0 / a1

A = np.diag([a1, a2])

print("\n========== 標本分散 ==========")
print(sample_variance)

print("\n========== 正規化行列 A ==========")
print(A)

print("\ndet(A) =", np.linalg.det(A))


# ============================================================
# 4. 正規化後のパターン
# ============================================================

Z = (A @ X_centered.T).T

print("\n========== 正規化後のパターン ==========")

for i, z in enumerate(Z, start=1):
    print(f"z{i} = {z}")

# 正規化後の標本分散を確認
normalized_variance = np.var(Z, axis=0, ddof=1)

print("\n正規化後の標本分散")
print(normalized_variance)


# ============================================================
# 5. 経験共分散行列
# ============================================================

# KL展開では分母を N とする
covariance = (Z.T @ Z) / N

print("\n========== 経験共分散行列 ==========")
print(covariance)


# ============================================================
# 6. 固有値・固有ベクトル
# ============================================================

# 対称行列用の固有値計算
eigenvalues, eigenvectors = np.linalg.eigh(covariance)

print("\n========== 固有値 ==========")
print(eigenvalues)

print("\n========== 固有ベクトル ==========")
print(eigenvectors)


# ============================================================
# 7. 最大固有値に対応する固有ベクトル
# ============================================================

max_index = np.argmax(eigenvalues)

# 1次元特徴空間への変換ベクトル
u = eigenvectors[:, max_index]

print("\n========== KL展開の変換ベクトル ==========")
print(u)

print("最大固有値 =", eigenvalues[max_index])


# ============================================================
# 8. 1次元特徴空間への変換
# ============================================================

# y_n = u^T z_n
Y = Z @ u

# 1次元軸上の射影点（2次元座標）
P = np.outer(Y, u)

print("\n========== KL展開後のパターン ==========")

for i, y in enumerate(Y, start=1):
    print(f"y{i} = {y:.6f}")

print("\n========== 2次元平面上の射影点 ==========")

for i, p in enumerate(P, start=1):
    print(f"p{i} = {p}")


# ============================================================
# 9. 2次元特徴空間上にKL展開の軸と射影を描画
# ============================================================

plt.figure(figsize=(9, 9))

# 正規化後のパターン
plt.scatter(
    Z[:, 0],
    Z[:, 1],
    color="blue",
    s=80,
    label="Normalized patterns",
    zorder=3
)

# KL展開による1次元特徴空間の軸
t = np.linspace(-6, 6, 200)

axis_x = t * u[0]
axis_y = t * u[1]

plt.plot(
    axis_x,
    axis_y,
    color="red",
    linewidth=2,
    label="1D feature axis",
    zorder=2
)

# 各パターンから1次元軸への射影
for i in range(N):

    # 射影線
    plt.plot(
        [Z[i, 0], P[i, 0]],
        [Z[i, 1], P[i, 1]],
        linestyle="--",
        color="gray",
        linewidth=1
    )

    # 射影点
    plt.scatter(
        P[i, 0],
        P[i, 1],
        color="red",
        marker="x",
        s=100,
        zorder=4
    )

    # 元のパターンのラベル
    plt.annotate(
        f"z{i+1}",
        (Z[i, 0], Z[i, 1]),
        xytext=(6, 6),
        textcoords="offset points"
    )

    # 射影後の値のラベル
    plt.annotate(
        f"y{i+1}={Y[i]:.3f}",
        (P[i, 0], P[i, 1]),
        xytext=(6, -16),
        textcoords="offset points"
    )


# 軸の設定
plt.axhline(0, color="black", linewidth=0.5)
plt.axvline(0, color="black", linewidth=0.5)

plt.xlabel("Normalized feature 1")
plt.ylabel("Normalized feature 2")

plt.title("2D Feature Space and 1D KL Projection")

plt.axis("equal")
plt.grid(True)
plt.legend()

plt.tight_layout()

# グラフの保存
plt.savefig("problem2_projection.png", dpi=300)

plt.show()
