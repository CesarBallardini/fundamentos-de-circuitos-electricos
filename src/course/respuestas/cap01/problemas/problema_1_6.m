function problema_1_6()
  % Problema 1.6 (Alexander y Sadiku, 3.ª ed., sección 1.3): corriente a partir de una carga trapezoidal.
  % Figura 1.23: i = dq/dt es la pendiente del tramo recto de q(t) que contiene cada instante.
  T = [0, 2e-3, 8e-3, 12e-3];   % quiebres de q(t), s
  Q = [0, 80e-3, 80e-3, 0];     % carga en cada quiebre, C
  pendientes = diff(Q) ./ diff(T);          % A, una por tramo
  tramo = @(t) find(T <= t, 1, 'last');     % el tramo que contiene a t
  printf('a) i(1 ms) = %.6g A\n', pendientes(tramo(1e-3)));
  printf('b) i(6 ms) = %.6g A\n', pendientes(tramo(6e-3)));
  printf('c) i(10 ms) = %.6g A\n', pendientes(tramo(10e-3)));
end
