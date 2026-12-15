function problema_7_77()
  % Problema 7.77 (Alexander y Sadiku, 3.ª ed., sección 7.8): capacitor entre dos partes del circuito.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  vc = 30 * 20 / 25;   % nodo c, antes y después
  v0 = 5 * par([4, 6]) - vc;
  v_inf = 0 - vc;
  tau = (6 + par([20, 5])) * 0.1;
  texto = strrep(sprintf('$%.4g + %.4ge^{-%.4gt}$', v_inf, v0 - v_inf, 1 / tau), 'e^{-1t}', 'e^{-t}');
  printf('τ = %.6g s\n', tau);
  printf('v(0+) = %.6g V\n', v0);
  printf('v(∞) = %.6g V\n', v_inf);
  printf('v(t) = %s V\n', texto);
end
