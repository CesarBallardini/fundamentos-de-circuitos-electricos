function problema_12_68()
  % Problema 12.68 (Alexander y Sadiku, 3.ª ed., sección 12.10): alternador en estrella de 330 V y 8.4 A.
  % |S| = sqrt(3) VL IL; fp = P/|S|; Ip = IL; Vp = VL/sqrt(3).
  s = sqrt(3) * 330 * 8.4;
  printf('a) |S| = %.6g VA\n', s);
  printf('b) fp = %.6g\n', 4500 / s);
  printf('c) Ip = %.6g A\n', 8.4);
  printf('d) Vp = %.6g V\n', 330 / sqrt(3));
end
