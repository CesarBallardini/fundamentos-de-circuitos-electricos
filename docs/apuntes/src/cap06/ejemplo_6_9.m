function ejemplo_6_9()
  % Ejemplo 6.9 (Alexander y Sadiku, 3.ª ed., sección 6.4, p. 229): corriente y energía de un inductor.
  % v = 30 t^2 V en 5 H con i(0) = 0: i = (1/L) int_0^t v = 2 t^3 A; w = L i^2/2 en t = 5 s.
  % Respuesta del libro: i = 2t³ A y w = 156.25 kJ en t = 5 s.
  L = 5;                               % H
  v = @(t) 30 * t.^2;                  % V
  i5 = integral(v, 0, 5) / L;          % A, con i(0) = 0
  w_potencia = integral(@(t) v(t) .* 2 .* t.^3, 0, 5);   % int v i dt, con i = 2 t^3
  printf('i(t) = %s A\n', '$2t^3$');
  printf('i(5 s) = %.6g A\n', i5);
  printf('w(5 s) = %.6g kJ\n', 0.5 * L * i5^2 / 1e3);
  printf('w por la potencia = %.6g kJ\n', w_potencia / 1e3);
end
