function problema_1_8()
  % Problema 1.8 (Alexander y Sadiku, 3.ª ed., sección 1.3): carga total con una corriente en rampa y meseta.
  % Figura 1.25: q = ∫ i dt, el área bajo la curva poligonal i(t).
  T = [0, 1e-3, 2e-3];      % s
  i = [0, 10e-3, 10e-3];    % A
  q = trapz(T, i);          % C: área bajo i(t)
  printf('q = %.6g μC\n', q * 1e6);
end
