function problema_de_practica_7_2()
  % Problema de práctica 7.2 (Alexander y Sadiku, 3.ª ed., sección 7.2, p. 259): carga previa y descarga.
  % Figura 7.10: 24 V y 6 Ω con un interruptor que se abre en t = 0; 1/6 F en paralelo con 12 Ω y 4 Ω.
  % Respuesta del libro: v = 8e^(−2t) V, wC(0) = 5.33 J.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  C = 1/6;
  R_p = par([12 4]);
  v0 = 24 * R_p / (6 + R_p);
  tau = R_p * C;
  printf('v(0) = %.6g V\n', v0);
  printf('τ = %.6g s\n', tau);
  printf('wC(0) = %.6g J\n', 0.5 * C * v0^2);
  printf('v(1 s) = %.6g V\n', v0 * exp(-1 / tau));
end
