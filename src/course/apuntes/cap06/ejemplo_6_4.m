function ejemplo_6_4()
  % Ejemplo 6.4 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 221): la corriente de un capacitor con tensión triangular.
  % Tensión triangular de la figura 6.9 sobre 200 µF: i = C por la pendiente de cada tramo.
  % Respuesta del libro: i = 10 mA en 0 < t < 1 s, −10 mA en 1 < t < 3 s, 10 mA en 3 < t < 4 s y 0 para t > 4 s.
  C = 200e-6;                  % F
  t = [0 1 3 4 5];             % s (de 4 a 5 s la tensión ya es nula)
  v = [0 50 -50 0 0];          % V
  i = C * diff(v) ./ diff(t);  % A, constante en cada tramo
  printf('i en 0 < t < 1 s = %.6g mA\n', i(1) * 1e3);
  printf('i en 1 < t < 3 s = %.6g mA\n', i(2) * 1e3);
  printf('i en 3 < t < 4 s = %.6g mA\n', i(3) * 1e3);
  printf('i en t > 4 s = %.6g mA\n', i(4) * 1e3);
end
