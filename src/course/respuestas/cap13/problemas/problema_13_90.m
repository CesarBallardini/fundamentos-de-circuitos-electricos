function problema_13_90()
  % Problema 13.90 (Alexander y Sadiku, 3.ª ed., sección 13.9): vueltas y corrientes de un transformador de 4 kVA.
  % n = 240/2400; N1 = N2/n; I = S/V.
  n = 240 / 2400;
  N2 = 250;
  printf('n = %.6g\n', n);
  printf('N2 = %.6g vueltas\n', N2);
  printf('N1 = %.6g vueltas\n', N2 / n);
  printf('I1 = %.6g A\n', 4e3 / 2400);
  printf('I2 = %.6g A\n', 4e3 / 240);
end
