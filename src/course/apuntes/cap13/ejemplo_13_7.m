function ejemplo_13_7()
  % Ejemplo 13.7 (Alexander y Sadiku, 3.ª ed., sección 13.5, p. 578): vueltas y corrientes nominales.
  % n = V2/V1; N1 = N2/n; I = S/V.
  % Respuesta del libro: n = 0.05, N1 = 1000 vueltas, I1 = 4 A, I2 = 80 A.
  V1 = 2400; V2 = 120; S = 9600; N2 = 50;
  n = V2 / V1;
  printf('n = %.6g\n', n);
  printf('N1 = %.6g vueltas\n', N2 / n);
  printf('I1 = %.6g A\n', S / V1);
  printf('I2 = %.6g A\n', S / V2);
end
