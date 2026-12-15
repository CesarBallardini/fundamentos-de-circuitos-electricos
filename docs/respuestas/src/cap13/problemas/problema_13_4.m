function problema_13_4()
  % Problema 13.4 (Alexander y Sadiku, 3.ª ed., sección 13.2): inductancia equivalente en serie y en paralelo.
  % a) v = (L1 + M) di/dt + (L2 + M) di/dt.
  % b) di1/dt = (L2 - M) v/(L1 L2 - M^2), di2/dt = (L1 - M) v/(L1 L2 - M^2); Leq = v/(di1/dt + di2/dt).
  printf('Leq a) = %s H\n', '$L_1 + L_2 + 2M$');
  printf('Leq b) = %s H\n', '$(L_1L_2 - M^2)/(L_1 + L_2 - 2M)$');
end
