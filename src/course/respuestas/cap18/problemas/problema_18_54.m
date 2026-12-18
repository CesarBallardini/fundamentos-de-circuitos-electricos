function problema_18_54()
  % Problema 18.54 (Alexander y Sadiku, 3.ª ed., sección 18.5): energía de una exponencial.
  % Señal f = 4e^(−t)u(t); energía total (en 1 Ω).
  % Planteo: W = ∫ 16e^(−2t) dt = 8 = (1/π) ∫ 16/(1 + ω²) dω de 0 a ∞.
  W = integral(@(t) (4 * exp(-t)).^2, 0, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10);
  printf('W = %.6g J\n', W);
end
