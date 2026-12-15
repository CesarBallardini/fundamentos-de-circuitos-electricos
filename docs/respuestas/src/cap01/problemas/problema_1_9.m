function problema_1_9()
  % Problema 1.9 (Alexander y Sadiku, 3.ª ed., sección 1.3): carga acumulada en 1, 3 y 5 s.
  % Figura 1.26: q(t) = ∫ i dτ entre 0 y t, por trapecios bajo la curva poligonal.
  T = [0, 1, 2, 4, 5];       % quiebres de i(t), s
  I = [10, 10, 5, 5, 0];     % corriente en cada quiebre, A
  carga_hasta = @(t) trapz([T(T < t), t], interp1(T, I, [T(T < t), t]));   % C
  printf('a) q(1 s) = %.6g C\n', carga_hasta(1));
  printf('b) q(3 s) = %.6g C\n', carga_hasta(3));
  printf('c) q(5 s) = %.6g C\n', carga_hasta(5));
end
