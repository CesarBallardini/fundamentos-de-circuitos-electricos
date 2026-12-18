function ejemplo_7_22()
  % Ejemplo 7.22 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 299): bobina de encendido de un automóvil.
  % Respuesta del libro: I = 3 A, W = 27 mJ y V = 18 kV.
  R = 4; L = 6e-3; Vs = 12; dt = 1e-6;
  I_final = Vs / R;
  printf('I = %.6g A\n', I_final);
  printf('w = %.6g mJ\n', 0.5 * L * I_final^2 * 1e3);
  printf('v = %.6g kV\n', L * I_final / dt / 1e3);
end
