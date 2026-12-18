function ejemplo_12_15()
  % Ejemplo 12.15 (Alexander y Sadiku, 3.ª ed., sección 12.10, p. 540): dos wattímetros en una estrella balanceada.
  % IL = Vp/|ZY|; P1 = VL IL cos(θ + 30°), P2 = VL IL cos(θ - 30°); QT = sqrt(3) (P2 - P1).
  % Respuesta del libro: IL = 12 A; P1 = 980.48 W, P2 = 2478.1 W; PT = 3.459 kW, QT = 2.594 kvar (el libro redondea IL a 12 A).
  z_y = 8 + 6j;
  vl = 208;
  il = vl / sqrt(3) / abs(z_y);
  theta = angle(z_y) * 180 / pi;
  p1 = vl * il * cos((theta + 30) * pi / 180);
  p2 = vl * il * cos((theta - 30) * pi / 180);
  printf('IL = %.6g A\n', il);
  printf('P1 = %.6g W\n', p1);
  printf('P2 = %.6g W\n', p2);
  printf('PT = %.6g W\n', p1 + p2);
  printf('QT = %.6g var\n', sqrt(3) * (p2 - p1));
end
