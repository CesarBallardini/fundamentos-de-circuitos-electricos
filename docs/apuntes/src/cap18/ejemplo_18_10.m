function ejemplo_18_10()
  % Ejemplo 18.10 (Alexander y Sadiku, 3.ª ed., sección 18.5, pp. 834–835): la energía en una banda de frecuencias.
  % v = e^(−2t)u(t) V sobre 1 Ω: |F|² = 1/(4 + ω²); W = (1/π) ∫ |F|² dω de 0 a ∞, y de 0 a 10 para la banda.
  % Respuesta del libro: W = 0.25 J, 0.218 J en la banda, 87.4 %.
  F2 = @(w) 1 ./ (4 + w.^2);   % |F(ω)|²
  W = integral(F2, 0, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10) / pi;
  W_banda = integral(F2, 0, 10, 'AbsTol', 1e-12, 'RelTol', 1e-10) / pi;
  printf('W total = %.6g J\n', W);
  printf('W en |ω| < 10 rad/s = %.6g J\n', W_banda);
  printf('porcentaje = %.6g %%\n', 100 * W_banda / W);
end
