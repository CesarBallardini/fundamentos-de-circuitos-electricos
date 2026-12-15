function problema_7_75()
  % Problema 7.75 (Alexander y Sadiku, 3.ª ed., sección 7.7): no inversor con un RC paralelo en la realimentación.
  vs = 4; R = 10e3; C = 2e-6; v0 = 1;
  io = -vs / 20e3;   % corriente del paralelo RC, del nodo inversor hacia la salida
  v_inf = io * R;
  tau = R * C;
  vo0 = vs - v0; vo_inf = vs - v_inf;
  k = 1 / tau;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', vo_inf);
  printf('vo(t) = %s V\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', vo_inf, vo_inf - vo0, k));
  printf('io(t), t > 0 = %.6g mA\n', io * 1e3);
  printf('v(t) = %s V\n', sprintf('$%.4g + %.4ge^{-%.4gt}$', v_inf, v0 - v_inf, k));
end
