function ejemplo_7_11()
  % Ejemplo 7.11 (Alexander y Sadiku, 3.ª ed., sección 7.5, pp. 278–279): dos fuentes y una corriente que salta.
  % 30u(t) V y 10 Ω (i) hasta el nodo de C = 1/4 F (v) y 20 Ω; una fuente de 10 V se desconecta en t = 0.
  % Respuesta del libro: v = 10 V e i = −1 A para t < 0; v = 20 − 10e^(−0.6t) V e i = 1 + e^(−0.6t) A para t > 0.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  C = 0.25;
  v_antes = 10;                   % la fuente de 10 V fija la tensión del capacitor
  i_antes = (0 - v_antes) / 10;   % 30u(t) = 0 antes de t = 0
  v_inf = 30 * 20 / (10 + 20);
  tau = par([10, 20]) * C;
  i0 = (30 - v_antes) / 10;       % en 0+ el capacitor sigue en 10 V
  i_inf = 30 / (10 + 20);
  k = 1 / tau;
  printf('v, t < 0 = %.6g V\n', v_antes);
  printf('i, t < 0 = %.6g A\n', i_antes);
  printf('τ = %.6g s\n', tau);
  printf('v(t), t > 0 = %s V\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', v_inf, v_inf - v_antes, k));
  printf('i(t), t > 0 = %s A\n', strrep(sprintf('$%.4g + %.4ge^{-%.4gt}$', i_inf, i0 - i_inf, k), '+ 1e', '+ e'));
  printf('i(0+) = %.6g A\n', i0);
  printf('v(∞) = %.6g V\n', v_inf);
  printf('i(∞) = %.6g A\n', i_inf);
end
