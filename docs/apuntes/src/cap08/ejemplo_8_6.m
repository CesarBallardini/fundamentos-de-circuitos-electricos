function ejemplo_8_6()
  % Ejemplo 8.6 (Alexander y Sadiku, 3.ª ed., sección 8.4, pp. 330–331): un RLC paralelo que queda sin fuente.
  % 40 V y 30 ohm hasta p; interruptor de p a tierra; 0.4 H de p a n; 50 ohm y 20 uF de n a tierra.
  % Respuesta del libro: v(t) = -5.156e^(-854t) + 30.16e^(-146t) V (con omega0 redondeado a 354).
  Vs = 40;  R1 = 30;  R = 50;  L = 0.4;  C = 20e-6;
  i0 = -Vs / (R1 + R);
  v0 = -R * i0;
  dv0 = -(v0 + R * i0) / (R * C);   % (8.38)
  alfa = 1 / (2 * R * C);
  omega0 = 1 / sqrt(L * C);
  raiz = sqrt(alfa^2 - omega0^2);
  [a_lento, a_rapido] = coeficientes(alfa, omega0, v0, dv0);
  imprimir({'i(0) [A]', i0; 'v(0) [V]', v0; 'dv/dt(0) [V/s]', dv0; 'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; ...
            's1 [1/s]', -alfa - raiz; 's2 [1/s]', -alfa + raiz; 'A1 [V]', a_rapido; 'A2 [V]', a_lento});
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end

function [c1, c2] = coeficientes(alfa, omega0, x0, dx0)
  % Coeficientes de x(t) - x(inf), con x0 y dx0 su valor y su derivada en 0+.
  % Sobreamortiguado: A1 e^(s1 t) + A2 e^(s2 t), con s1 la raíz lenta; crítico: (A1 + A2 t) e^(-alfa t);
  % subamortiguado: (B1 cos(wd t) + B2 sin(wd t)) e^(-alfa t).
  if abs(alfa - omega0) <= 1e-9 * omega0
    c1 = x0;
    c2 = dx0 + alfa * x0;
  elseif alfa > omega0
    raiz = sqrt(alfa^2 - omega0^2);
    s1 = -alfa + raiz;
    s2 = -alfa - raiz;
    c1 = (dx0 - s2 * x0) / (s1 - s2);
    c2 = x0 - c1;
  else
    omega_d = sqrt(omega0^2 - alfa^2);
    c1 = x0;
    c2 = (dx0 + alfa * x0) / omega_d;
  end
end
