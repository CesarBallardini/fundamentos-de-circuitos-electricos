function problema_13_94()
  % Problema 13.94 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un 440/110 V como autotransformador.
  % Serie aditiva: 440 + 110 V; serie opuesta: 440 - 110 V.
  V_alta = 440; V_baja = 110;
  printf('V salida incorrecta = %.6g V\n', V_alta - V_baja);
  printf('V salida correcta = %.6g V\n', V_alta + V_baja);
end
