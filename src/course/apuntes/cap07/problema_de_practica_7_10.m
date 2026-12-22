function problema_de_practica_7_10()
  % Problema de práctica 7.10 (Alexander y Sadiku, 3.ª ed., sección 7.5, p. 278): se conecta una segunda fuente.
  % Figura 7.44: 10 V y 2 Ω al nodo a (1/3 F, v); el interruptor une a, por 6 Ω, con una fuente de −5 V.
  % Respuesta del libro: v = −5 + 15e^(−2t) V, v(0.5) = 0.5182 V. Errata: v(∞) = 6.25 V, v = 6.25 + 3.75e^(−2t) V, v(0.5) = 7.630 V.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  C = 1/3; v0 = 10;
  v_inf = (10 / 2 + (-5) / 6) / (1/2 + 1/6);   % LCK en a con el capacitor abierto
  tau = par([2 6]) * C;
  printf('v(0) = %.6g V\n', v0);
  printf('v(∞) = %.6g V\n', v_inf);
  printf('τ = %.6g s\n', tau);
  printf('v(0.5 s) = %.6g V\n', v_inf + (v0 - v_inf) * exp(-0.5 / tau));
end
