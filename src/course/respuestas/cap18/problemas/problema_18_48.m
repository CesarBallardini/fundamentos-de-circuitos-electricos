function problema_18_48()
  % Problema 18.48 (Alexander y Sadiku, 3.ª ed., sección 18.4): integrador inversor con entrada exponencial.
  % Integrador inversor de 20 kΩ y 20 µF, entrada 2e^(−t)u(t) V; io es la corriente de la carga de 20 kΩ.
  % Planteo: Vo = −Vs/(jωRC) + πδ(ω)·(−Vs(0)/RC) (integración), con RC = 0.4 s: vo = −5(1 − e^(−t))u(t) V; io =
  % vo/20 kΩ.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('io(t) = %s mA\n', '$-0.25(1 - e^{-t})u(t)$');
end
