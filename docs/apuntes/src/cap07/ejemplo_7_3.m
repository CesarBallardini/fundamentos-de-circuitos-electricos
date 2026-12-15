function ejemplo_7_3()
  % Ejemplo 7.3 (Alexander y Sadiku, 3.ª ed., sección 7.3, pp. 261–262): circuito RL con una fuente dependiente.
  % 0.5 H (i, i(0) = 10 A) en paralelo con 2 Ω (ix) y con 4 Ω + fuente 3i; V = -i/3 por la LCK.
  % Respuesta del libro: i(t) = 10e^(−(2/3)t) A e ix(t) = −1.667e^(−(2/3)t) A para t > 0 (τ = 1.5 s).
  L = 0.5; i0 = 10;
  R_Th = (1 - 3 / 4) / (1 / 2 + 1 / 4);   % LCK: V = -R_Th i
  tau = L / R_Th;
  ix0 = -R_Th * i0 / 2;
  k = 1 / tau;
  printf('R_Th = %.6g Ω\n', R_Th);
  printf('τ = %.6g s\n', tau);
  printf('i(t) = %s A\n', sprintf('$%.4ge^{-%.4gt}$', i0, k));
  printf('ix(t) = %s A\n', sprintf('$%.4ge^{-%.4gt}$', ix0, k));
  printf('ix(0+) = %.6g A\n', ix0);
end
