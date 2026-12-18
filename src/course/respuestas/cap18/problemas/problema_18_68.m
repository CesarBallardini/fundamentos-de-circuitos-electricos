function problema_18_68()
  % Problema 18.68 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): energía de 50e^(−2|t|) en una banda.
  % Tensión v = 50e^(−2|t|) V; porcentaje de la energía en 1 Ω entre 1 y 5 rad/s.
  % Planteo: V = 200/(4 + ω²); W = 2500 ∫ e^(−4|t|) dt = 1250 J; la banda, (1/π) ∫ 40 000/(4 + ω²)² dω entre 1 y 5,
  % da la fracción (2/π)[arctan 2.5 − arctan 0.5 + 10/29 − 2/5].
  W = 2 * integral(@(t) (50 * exp(-2 * t)).^2, 0, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10);   % señal par
  W_banda = integral(@(w) (200 ./ (4 + w.^2)).^2, 1, 5, 'AbsTol', 1e-12, 'RelTol', 1e-10) / pi;   % V = 200/(4 + ω²)
  printf('W = %.6g J\n', W);
  printf('porcentaje = %.6g %%\n', 100 * W_banda / W);
end
