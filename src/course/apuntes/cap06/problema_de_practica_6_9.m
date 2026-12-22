function problema_de_practica_6_9()
  % Problema de práctica 6.9 (Alexander y Sadiku, 3.ª ed., sección 6.4, p. 229): corriente y energía a partir de v.
  % v = 10(1 - t) V en 2 H, i(0) = 2 A: i = 2 + 5t - 2.5t^2 A.
  % Respuesta del libro: -18 A y 320 J (errata: 324 J).
  L = 2; i0 = 2;                          % H, A
  i = @(t) i0 + (10 * t - 5 * t^2) / L;   % la integral de 10(1 - tau) es 10t - 5t^2
  printf('i(t) = $2+5t-2.5t^2$ A\n');
  printf('i(4 s) = %.6g A\n', i(4));
  printf('w(4 s) = %.6g J\n', 0.5 * L * i(4)^2);
end
