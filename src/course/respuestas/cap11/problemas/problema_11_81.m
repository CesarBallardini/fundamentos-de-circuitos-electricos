function problema_11_81()
  % Problema 11.81 (Alexander y Sadiku, 3.ª ed., sección 11.9): corriente de un secador.
  % Irms = P/(Vrms fp).
  Irms = 600 / (120 * 0.92);
  printf('I rms = %.6g A\n', Irms);
end
