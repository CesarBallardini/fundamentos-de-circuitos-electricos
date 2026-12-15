function problema_16_37()
  % Problema 16.37 (Alexander y Sadiku, 3.ª ed., sección 16.4): admitancias de una red con fuente controlada.
  % b) I2 = (Vx - 4Vx)/(2s) = -1.5 Vx/s.
  % a) Nodo x: (Vs - Vx)/3 = 0.5 s Vx + I2, Vx = s Vs/(1.5s^2 + s - 4.5); I1/Vs = (s^2 - 3)/(3s^2 + 2s - 9).
  printf('a) I1/Vs = %s S\n', '$\frac{0.3333s^{2} - 1}{(s - 1.431)(s + 2.097)}$');
  printf('b) I2/Vx = %s S\n', '$-\frac{1.5}{s}$');
end
