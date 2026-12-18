function problema_5_4()
  % Problema 5.4 (Alexander y Sadiku, 3.ª ed., sección 5.2): la entrada inversora que da una salida dada.
  % De vo = A (v2 - v1): v1 = v2 - vo/A.
  A = 2e6; v2 = 1e-3; vo = -4.0;
  printf('v1 = %.6g mV\n', (v2 - vo / A) * 1e3);
end
