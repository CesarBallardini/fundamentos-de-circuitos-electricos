function ejemplo_6_15()
  % Ejemplo 6.15 (Alexander y Sadiku, 3.ª ed., sección 6.6, pp. 237–240): una computadora analógica de segundo orden.
  % vo'' + 2 vo' + vo = 10 sen 4t, vo(0) = -4, vo'(0) = 1: solución exacta (c1 + c2 t) exp(-t) + A sen 4t + B cos 4t.
  % Respuesta del libro: el circuito de la figura 6.40c) (un integrador sumador que da vo', un integrador que da -vo y un inversor).
  x = [-15 -8; 8 -15] \ [10; 0];   % particular A sen 4t + B cos 4t
  A = x(1); B = x(2);
  c1 = -4 - B;                     % vo(0) = c1 + B = -4
  c2 = 1 + c1 - 4 * A;             % vo'(0) = -c1 + c2 + 4A = 1
  vo = @(t) (c1 + c2 * t) * exp(-t) + A * sin(4 * t) + B * cos(4 * t);
  printf('vo(0.5 s) = %.6g V\n', vo(0.5));
  printf('vo(1 s) = %.6g V\n', vo(1));
  printf('vo(2 s) = %.6g V\n', vo(2));
  printf('vo(5 s) = %.6g V\n', vo(5));
end
