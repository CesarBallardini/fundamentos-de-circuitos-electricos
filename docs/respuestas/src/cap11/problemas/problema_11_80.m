function problema_11_80()
  % Problema 11.80 (Alexander y Sadiku, 3.ª ed., sección 11.9): corriente y lectura de un wattímetro.
  % Irms = Vrms/|Z|; P = Vrms Irms fp.
  Irms = 110 / 6.4;
  printf('a) I rms = %.6g A\n', Irms);
  printf('b) P wattímetro = %.6g W\n', 110 * Irms * 0.825);
end
