function problema_de_practica_7_1()
  % Problema de práctica 7.1 (Alexander y Sadiku, 3.ª ed., sección 7.2, p. 258): descarga en una red de resistores.
  % Figura 7.7: 12 Ω ∥ 6 Ω (vx), 8 Ω (io hacia la derecha) y el capacitor de 1/3 F con vC(0) = 30 V.
  % Respuesta del libro: vC = 30e^(−0.25t) V, vx = 10e^(−0.25t) V, io = −2.5e^(−0.25t) A.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  C = 1/3; v0 = 30;
  R_eq = 8 + par([12 6]);
  tau = R_eq * C;
  vx0 = par([12 6]) / R_eq * v0;   % divisor de tensión
  io0 = (vx0 - v0) / 8;
  printf('R_eq = %.6g Ω\n', R_eq);
  printf('τ = %.6g s\n', tau);
  printf('vx(0) = %.6g V\n', vx0);
  printf('io(0) = %.6g A\n', io0);
  printf('vC(4 s) = %.6g V\n', v0 * exp(-4 / tau));
end
