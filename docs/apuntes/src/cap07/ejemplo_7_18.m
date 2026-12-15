function ejemplo_7_18()
  % Ejemplo 7.18 (Alexander y Sadiku, 3.ª ed., sección 7.8, pp. 290–292): dos interruptores en t = 0.
  % Izquierda: 30 V, 12 Ω y un interruptor que se cierra hacia 6 Ω; derecha: 6 Ω y un interruptor que se abre hacia 3 Ω y 4 A.
  % Respuesta del libro: v(t) = 10 − 18e^(−t) V para t > 0.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  C = 0.1;
  v0 = 0 - 4 * par([6, 3]);   % antes: izquierda a 0 V, derecha alimentada por los 4 A
  V_Th = 30 * 6 / (12 + 6);
  R_Th = par([12, 6]) + 6;
  tau = R_Th * C;
  texto = strrep(sprintf('$%.4g - %.4ge^{-%.4gt}$', V_Th, V_Th - v0, 1 / tau), 'e^{-1t}', 'e^{-t}');
  printf('v(0) = %.6g V\n', v0);
  printf('v(∞) = %.6g V\n', V_Th);
  printf('τ = %.6g s\n', tau);
  printf('v(t) = %s V\n', texto);
end
