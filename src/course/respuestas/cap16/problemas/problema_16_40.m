function problema_16_40()
  % Problema 16.40 (Alexander y Sadiku, 3.ª ed., sección 16.4): respuestas al impulso y al escalón de un RL.
  % H = R/(R + sL) = (R/L)/(s + R/L); h(t) = (R/L) e^(-Rt/L); H/s = 1/s - 1/(s + R/L) da y(t) = 1 - e^(-Rt/L).
  printf('H(s) = %s\n', '$\frac{R}{R + sL}$');
  printf('a) h(t) = %s 1/s\n', '$\frac{R}{L}e^{-Rt/L}$');
  printf('b) y(t) = %s\n', '$1 - e^{-Rt/L}$');
end
