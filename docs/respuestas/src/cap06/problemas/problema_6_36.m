function problema_6_36()
  % Problema 6.36 (Alexander y Sadiku, 3.ª ed., sección 6.4): tensión, potencia y energía de un inductor.
  % i = 30t exp(-2t) A en 12 mH: v = L di/dt = 0.36(1 - 2t) exp(-2t) V; p = v i y w = L i^2/2 en 1 s.
  L = 12e-3;                     % H
  a = L * 30;                    % V, coeficiente de (1 - 2t) exp(-2t)
  i1 = 30 * exp(-2);             % A en t = 1 s
  v1 = a * (1 - 2) * exp(-2);    % V en t = 1 s
  printf('a) v(t) = %s V\n', sprintf('$%g(1-2t)e^{-2t}$', a));
  printf('b) p(1 s) = %.6g W\n', v1 * i1);
  printf('c) w(1 s) = %.6g J\n', 0.5 * L * i1^2);
end
