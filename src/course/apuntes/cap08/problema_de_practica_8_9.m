function problema_de_practica_8_9()
  % Problema de práctica 8.9 (Alexander y Sadiku, 3.ª ed., sección 8.7, p. 341): una fuente de corriente que se conecta.
  % 10 ohm con 1/20 F (v); 2 A con un interruptor que se cierra en t = 0; 4 ohm con 2 H (i), en paralelo.
  % Respuesta del libro: v(t) = 8(1 - e^(-5t)) V, i(t) = 2(1 - e^(-5t)) A.
  Is = 2;  R10 = 10;  C = 1 / 20;  R4 = 4;  L = 2;
  v0 = 0;  i0 = 0;
  dv0 = Is / C;
  di0 = (R10 * Is + v0 - R4 * i0) / L;
  v_inf = R4 * Is;
  i_inf = Is;
  alfa = (R10 + R4) / (2 * L);
  omega0 = 1 / sqrt(L * C);
  raiz = sqrt(alfa^2 - omega0^2);
  [a1, a2] = coeficientes(alfa, omega0, v0 - v_inf, dv0);
  [b1, b2] = coeficientes(alfa, omega0, i0 - i_inf, di0);
  imprimir({'dv/dt(0+) [V/s]', dv0; 'di/dt(0+) [A/s]', di0; 'v(∞) [V]', v_inf; 'i(∞) [A]', i_inf; ...
            'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; 's1 [1/s]', -alfa + raiz; 's2 [1/s]', -alfa - raiz; ...
            'v: coeficiente de e^(s1·t) [V]', a1; 'v: coeficiente de e^(s2·t) [V]', a2; ...
            'i: coeficiente de e^(s1·t) [A]', b1; 'i: coeficiente de e^(s2·t) [A]', b2; ...
            'v(0.2 s) [V]', v_inf + valor(alfa, omega0, a1, a2, 0.2); ...
            'i(0.2 s) [A]', i_inf + valor(alfa, omega0, b1, b2, 0.2)});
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

function x = valor(alfa, omega0, c1, c2, t)
  % x(t) - x(inf) con los coeficientes de coeficientes(), en el instante t.
  if abs(alfa - omega0) <= 1e-9 * omega0
    x = (c1 + c2 * t) .* exp(-alfa * t);
  elseif alfa > omega0
    raiz = sqrt(alfa^2 - omega0^2);
    x = c1 * exp((-alfa + raiz) * t) + c2 * exp((-alfa - raiz) * t);
  else
    omega_d = sqrt(omega0^2 - alfa^2);
    x = exp(-alfa * t) .* (c1 * cos(omega_d * t) + c2 * sin(omega_d * t));
  end
end
