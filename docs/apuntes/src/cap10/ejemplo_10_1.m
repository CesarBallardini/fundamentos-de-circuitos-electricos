function ejemplo_10_1()
  % Ejemplo 10.1 (Alexander y Sadiku, 3.ª ed., sección 10.2, pp. 414–415): análisis nodal con una fuente dependiente.
  % Planteo nodal modificado con fasores: incógnitas [Vs; V1; V2; IV]. La fuente dependiente 2 ix entra en
  % el nodo 2, con ix = jwC V1 (corriente del capacitor). La suma de las potencias complejas absorbidas es cero.
  % Respuesta del libro: V1 = 18.97∠18.43° V, V2 = 13.91∠198.3° V (errata: 13.91∠−161.57° V),
  % ix = 7.59 cos(4t + 108.4°) A.
  w = 4;                                      % rad/s
  yR = 1/10; yC = 1i*w*0.1; yL1 = 1/(1i*w*1); yL2 = 1/(1i*w*0.5);
  A = [ yR, -yR,              0,          1;    % nodo s
       -yR,  yR + yC + yL1,  -yL1,        0;    % nodo 1
        0,  -yL1 - 2*yC,      yL1 + yL2,  0;    % nodo 2 (entra 2 Ix)
        1,   0,               0,          0];   % fuente: Vs = 20
  x = A \ [0; 0; 0; 20];
  Vs = x(1); V1 = x(2); V2 = x(3); IV = x(4);
  Ix = yC*V1;
  % Potencia compleja absorbida, S = V I* / 2 (fasores de pico): R 10 Ω, C, L 1 H, L 0.5 H, fuente, 2 Ix.
  S = [(Vs - V1)*conj(yR*(Vs - V1)), V1*conj(Ix), (V1 - V2)*conj(yL1*(V1 - V2)), ...
       V2*conj(yL2*V2), Vs*conj(IV), (0 - V2)*conj(2*Ix)] / 2;
  suma = sum(S);
  printf('V1 = %.6g%+.6gi V\n', partes(V1));
  printf('V2 = %.6g%+.6gi V\n', partes(V2));
  printf('Ix = %.6g%+.6gi A\n', partes(Ix));
  printf('ix(t) = %s A\n', senoide(Ix, w, 0));
  printf('suma de potencias complejas absorbidas = %.6g%+.6gi VA\n', partes(suma));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end

function texto = senoide(X, w, constante)
  % La función del tiempo constante + suma de |X| cos(w t + angulo de X), en KaTeX, entre signos de dólar.
  % X: fasores (valor pico, referencia coseno); w: sus pulsaciones en rad/s.
  terminos = {};
  if abs(constante) > 1e-12
    terminos{end + 1} = numero(constante);
  end
  for k = 1:numel(X)
    if abs(X(k)) > 1e-12
      terminos{end + 1} = coseno(X(k), w(k));
    end
  end
  texto = ['$' strjoin(terminos, ' + ') '$'];
end

function texto = coseno(X, w)
  % El término |X| cos(w t + angulo de X) en KaTeX.
  if w == 1
    variable = 't';
  elseif w >= 1e4 && log10(w) == round(log10(w))
    variable = sprintf('10^{%d}t', round(log10(w)));
  else
    variable = [numero(w) 't'];
  end
  fase = angle(X) * 180 / pi;
  if fase <= -180 + 1e-9
    fase = 180;                         % el ángulo en (-180°, 180°]
  else
    fase = round(fase * 1e10) / 1e10;
  end
  if abs(fase) >= 1e-9
    signo = '+';
    if fase < 0
      signo = '-';
    end
    variable = sprintf('%s %s %s^\\circ', variable, signo, numero(abs(fase)));
  end
  amplitud = numero(abs(X));
  if strcmp(amplitud, '1')
    amplitud = '';
  end
  texto = sprintf('%s\\cos(%s)', amplitud, variable);
end

function texto = numero(x)
  % x con 4 cifras significativas, como lo escribe KaTeX (una potencia de 10 como «×10^n»).
  if abs(x) < 1e-12
    texto = '0';
    return
  end
  texto = sprintf('%.4g', x);
  k = strfind(texto, 'e');
  if ~isempty(k)
    texto = sprintf('%s\\times 10^{%d}', texto(1:k - 1), str2double(texto(k + 1:end)));
  end
end
