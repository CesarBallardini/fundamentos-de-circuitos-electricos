function problema_de_practica_7_11()
  % Problema de práctica 7.11 (Alexander y Sadiku, 3.ª ed., sección 7.5, p. 279): una fuente que se apaga y otra que se conecta.
  % Figura 7.47: 20u(−t) V y 5 Ω (i) al nodo a (0.2 F, v); el interruptor une a con 10 Ω y una fuente de 3 A.
  % Respuesta del libro: i = 0 y v = 20 V para t < 0; i = −2(1 + e^(−1.5t)) A y v = 10(1 + e^(−1.5t)) V para t > 0.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  C = 0.2; v0 = 20;
  R_Th = par([5 10]);
  v_inf = 3 * R_Th;
  tau = R_Th * C;
  v = @(t) v_inf + (v0 - v_inf) * exp(-t / tau);
  printf('v(0−) = %.6g V\n', v0);
  printf('i(0−) = %.6g A\n', 0);
  printf('v(∞) = %.6g V\n', v_inf);
  printf('τ = %.6g s\n', tau);
  printf('i(0+) = %.6g A\n', -v(0) / 5);
  printf('v(1 s) = %.6g V\n', v(1));
  printf('i(1 s) = %.6g A\n', -v(1) / 5);
end
