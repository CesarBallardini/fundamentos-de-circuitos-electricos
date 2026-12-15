function ejemplo_3_5()
  % Ejemplo 3.5 (Alexander y Sadiku, 3.ª ed., sección 3.4, pp. 95–96): análisis de lazo con dos lazos.
  % LTK en los dos lazos (figura 3.18); I3 = i1 − i2, sin el residuo del redondeo.
  % Respuesta del libro: I1 = 1 A, I2 = 1 A, I3 = 0.
  A = [5 + 10, -10;           % lazo 1: −15 + 5i1 + 10(i1 − i2) + 10 = 0
       -10,    6 + 4 + 10];   % lazo 2: 6i2 + 4i2 + 10(i2 − i1) − 10 = 0
  b = [15 - 10; 10];
  x = A \ b;
  i1 = x(1); i2 = x(2);
  printf('I1 = %.6g A\n', i1);
  printf('I2 = %.6g A\n', i2);
  printf('I3 = %.6g A\n', round((i1 - i2) * 1e12) / 1e12 + 0);
end
