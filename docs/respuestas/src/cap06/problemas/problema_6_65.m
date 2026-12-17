function problema_6_65()
  % Problema 6.65 (Alexander y Sadiku, 3.ª ed., sección 6.5): dos inductores cargados que alimentan una caja negra.
  % Figura 6.87: i_k = i_k(0) - (1/L_k) int v, con v = 50 exp(-200t) mV; energía a la caja = int v i dt.
  v0 = 0.05; a = 200;                       % V, 1/s
  d1 = v0 / a / 5; d2 = v0 / a / 20;        % A, disminución de cada corriente
  i_inf = (4 - d1) + (-2 - d2);             % A
  caja = v0 * i_inf / a + v0 * (2 - i_inf) / (2 * a);   % J
  printf('a) w 5 H = %.6g J\n', 0.5 * 5 * 4^2);
  printf('a) w 20 H = %.6g J\n', 0.5 * 20 * 2^2);
  printf('b) w caja = %.6g mJ\n', caja * 1e3);
  printf('c) i1(t) = %s A\n', '$3.99995+5\times 10^{-5}e^{-200t}$');
  printf('c) i2(t) = %s A\n', '$-2.0000125+1.25\times 10^{-5}e^{-200t}$');
  printf('d) i(t) = %s A\n', '$1.9999375+6.25\times 10^{-5}e^{-200t}$');
end
