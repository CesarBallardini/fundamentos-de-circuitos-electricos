function ejemplo_7_1()
  % Ejemplo 7.1 (Alexander y Sadiku, 3.ª ed., sección 7.2, pp. 257–258): descarga de un capacitor en una red resistiva.
  % C = 0.1 F con vC(0) = 15 V en paralelo con 5 Ω y con 8 Ω + 12 Ω (vx, ix en el de 12 Ω).
  % Respuesta del libro: vC = 15e^(−2.5t) V, vx = 9e^(−2.5t) V, ix = 0.75e^(−2.5t) A (Req = 4 Ω, τ = 0.4 s).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  C = 0.1; v0 = 15;
  R_eq = par([5, 8 + 12]);
  tau = R_eq * C;
  vx0 = v0 * 12 / (8 + 12);   % divisor de tensión
  ix0 = vx0 / 12;
  k = 1 / tau;
  printf('R_eq = %.6g Ω\n', R_eq);
  printf('τ = %.6g s\n', tau);
  printf('vC(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', v0, k));
  printf('vx(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', vx0, k));
  printf('ix(t) = %s A\n', sprintf('$%.4ge^{-%.4gt}$', ix0, k));
  printf('vx(0) = %.6g V\n', vx0);
  printf('ix(0) = %.6g A\n', ix0);
end
