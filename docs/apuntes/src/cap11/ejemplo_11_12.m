function ejemplo_11_12()
  % Ejemplo 11.12 (Alexander y Sadiku, 3.ª ed., sección 11.6, p. 476): potencias, corriente e impedancia de una carga.
  % θ = acos(0.856); S = |S|∠θ; Irms = (S/Vrms)*; Z = Vrms/Irms.
  % Respuesta del libro: P = 10.27 kW, Q = 6.204 kVAR, pico de la corriente 141.4 A, Z = 1.2∠31.13° Ω.
  S_modulo = 12e3; fp = 0.856; Vrms = 120;   % VA, atrasado, V
  theta = acos(fp);
  S = S_modulo * exp(1i * theta);            % Q > 0: carga inductiva
  Irms = conj(S / Vrms);
  Z = Vrms / Irms;
  printf('P = %.6g kW\n', real(S) / 1e3);
  printf('Q = %.6g kVAR\n', imag(S) / 1e3);
  printf('I pico = %.6g A\n', abs(Irms) * sqrt(2));
  printf('Z = %.6g%+.6gj Ω\n', real(Z), imag(Z));
end
