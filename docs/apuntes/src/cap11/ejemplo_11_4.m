function ejemplo_11_4()
  % Ejemplo 11.4 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 463): la potencia promedio de cada elemento.
  % LCK en el nodo central: 4 = Va/j10 + (Va − Vs)/(−j5); P = ½Re(V I*) de cada elemento (convención
  % pasiva).
  % Respuesta del libro: P1 = −367.8 W, P2 = 160 W, P3 = 0, P4 = 0, P5 = 207.8 W.
  Is = 4;                          % A, pico, fuente de corriente (elemento 1)
  Vs = 60 * exp(1i * deg2rad(30)); % V, pico, fuente de tensión (elemento 5)
  R = 20; ZL = 10i; ZC = complex(0, -5);   % Ω, elementos 2, 3 y 4
  Va = (Is + Vs / ZC) / (1 / ZL + 1 / ZC); % LCK en el nodo central
  IL = Va / ZL;                    % baja por el inductor
  IC = (Va - Vs) / ZC;             % entra a la fuente de tensión por su +
  V1 = R * Is + Va;                % tensión de la fuente de corriente, + arriba
  printf('P1 fuente de corriente = %.6g W\n', -0.5 * real(V1 * Is));
  printf('P2 20 Ω = %.6g W\n', 0.5 * Is^2 * R);
  printf('P3 inductor = %.6g W\n', 0.5 * abs(IL)^2 * real(ZL));
  printf('P4 capacitor = %.6g W\n', 0.5 * abs(IC)^2 * real(ZC));
  printf('P5 fuente de tensión = %.6g W\n', 0.5 * real(Vs * conj(IC)));
end
