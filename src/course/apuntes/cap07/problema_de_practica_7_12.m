function problema_de_practica_7_12()
  % Problema de práctica 7.12 (Alexander y Sadiku, 3.ª ed., sección 7.6, p. 282): se abre el cortocircuito de una rama.
  % Figura 7.52: 3 A y 10 Ω en el nodo r; 1.5 H (i) de r a l; de l, 5 Ω y el interruptor que se abre en t = 0.
  % Respuesta del libro: i = (2 + e^(−10t)) A, t > 0.
  L = 1.5;
  i0 = 3;
  i_inf = 3 * 10 / (10 + 5);   % divisor de corriente
  tau = L / (5 + 10);
  printf('i(0) = %.6g A\n', i0);
  printf('i(∞) = %.6g A\n', i_inf);
  printf('τ = %.6g s\n', tau);
  printf('i(0.1 s) = %.6g A\n', i_inf + (i0 - i_inf) * exp(-0.1 / tau));
end
