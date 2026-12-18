function ejemplo_11_10()
  % Ejemplo 11.10 (Alexander y Sadiku, 3.ª ed., sección 11.5, p. 472): factor de potencia y potencia de una fuente.
  % Z = 6 + 4 || (−j2); fp = cos(∠Z); Irms = 30/|Z|; P = Irms² Re(Z).
  % Respuesta del libro: fp = 0.9734 adelantado, Irms = 4.286 A, P = 125 W (con |Z| redondeado a 7 Ω).
  Vrms = 30;                    % V
  Zp = 4 * -2i / (4 - 2i);      % 4 || (-j2)
  Z = 6 + Zp;
  Irms = Vrms / abs(Z);
  if imag(Z) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('fp = %.6g\n', cos(angle(Z)));
  printf('fp es = %s\n', tipo);
  printf('Irms = %.6g A\n', Irms);
  printf('P = %.6g W\n', Irms^2 * real(Z));
end
