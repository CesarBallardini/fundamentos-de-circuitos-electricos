function problema_de_practica_7_22()
  % Problema de práctica 7.22 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 299): la bobina de encendido.
  % Bobina de 20 mH y 5 Ω con 12 V; el interruptor se abre en 2 µs.
  % Respuesta del libro: 20 ms, 57.6 mJ y 24 kV.
  L = 20e-3; R = 5; V = 12; dt = 2e-6;
  I = V / R;
  tau = L / R;
  printf('I = %.6g A\n', I);
  printf('τ = %.6g ms\n', tau * 1e3);
  printf('t carga = %.6g ms\n', 5 * tau * 1e3);
  printf('w = %.6g mJ\n', 0.5 * L * I^2 * 1e3);
  printf('v = %.6g kV\n', L * I / dt / 1e3);
end
