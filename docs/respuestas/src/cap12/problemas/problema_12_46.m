function problema_12_46()
  % Problema 12.46 (Alexander y Sadiku, 3.ª ed., sección 12.7): tres resistencias de 100 Ω en estrella o en delta.
  % P = 3 V^2/R con V = VL/sqrt(3) en estrella y V = VL en delta.
  p_y = 3 * (110 / sqrt(3))^2 / 100;
  p_d = 3 * 110^2 / 100;
  if p_d > p_y
    mayor = 'delta (3 veces la de la estrella)';
  else
    mayor = 'estrella';
  end
  printf('P estrella = %.6g W\n', p_y);
  printf('P delta = %.6g W\n', p_d);
  printf('mayor = %s\n', mayor);
end
