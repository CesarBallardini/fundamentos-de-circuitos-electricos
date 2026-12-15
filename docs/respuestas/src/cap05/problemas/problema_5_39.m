function problema_5_39()
  % Problema 5.39 (Alexander y Sadiku, 3.ª ed., sección 5.6): la entrada que da una salida dada.
  % LCK en la tierra virtual: 2/10k + v2/20k - 1/50k = -vo/50k.
  Rf = 50e3; vo = -16.5;
  printf('v2 = %.6g V\n', (-vo / Rf - 2.0 / 10e3 - (-1.0) / 50e3) * 20e3);
end
