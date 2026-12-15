function problema_6_41()
  % Problema 6.41 (Alexander y Sadiku, 3.ª ed., sección 6.4): corriente y energía de un inductor en t = 1 s.
  % v = 20(1 - exp(-2t)) V en 2 H con i(0) = 0.3 A: i = i(0) + (1/L) int_0^t v; w = L i^2/2 en 1 s.
  L = 2;                                  % H
  v = @(t) 20 * (1 - exp(-2 * t));        % V
  i1 = 0.3 + integral(v, 0, 1) / L;       % A
  printf('i(1 s) = %.6g A\n', i1);
  printf('w(1 s) = %.6g J\n', 0.5 * L * i1^2);
end
