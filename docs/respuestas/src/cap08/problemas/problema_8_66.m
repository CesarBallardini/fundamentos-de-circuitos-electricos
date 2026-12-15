function problema_8_66()
  % Problema 8.66 (Alexander y Sadiku, 3.ª ed., sección 8.8): filtro con seguidor de 60 kΩ, 10 pF y 20 pF.
  R = 60e3;  C1 = 10e-12;  C2 = 20e-12;
  a1 = 2 / (R * C1);
  a0 = 1 / (R^2 * C1 * C2);
  imprimir({'ecuación', edo('v_o', a1, a0, [numero(a0) 'v_s']); 'α [Np/s]', a1 / 2; ...
            'ω0 [rad/s]', sqrt(a0); 'caso', tipo(a1 / 2, sqrt(a0))});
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

function texto = tipo(alfa, omega0)
  % Tipo de amortiguamiento a partir de alfa y omega0.
  if abs(alfa - omega0) <= 1e-9 * max(abs(alfa), abs(omega0))
    texto = 'críticamente amortiguado';
  elseif alfa > omega0
    texto = 'sobreamortiguado';
  else
    texto = 'subamortiguado';
  end
end

function texto = suma(terminos, tolerancia)
  % Suma KaTeX de términos {coeficiente, factor}; el coeficiente 1 se omite delante de un factor.
  % Se omiten los términos menores que tolerancia*(el mayor); con tolerancia 0, sólo los nulos.
  mayor = 0;
  for k = 1:size(terminos, 1)
    mayor = max(mayor, abs(terminos{k, 1}));
  end
  texto = '';
  for k = 1:size(terminos, 1)
    c = terminos{k, 1};
    factor = terminos{k, 2};
    if abs(c) <= tolerancia * mayor || c == 0
      continue
    end
    modulo = numero(abs(c));
    if isempty(factor)
      cuerpo = modulo;
    elseif strcmp(modulo, '1')
      cuerpo = factor;
    else
      cuerpo = [modulo factor];
    end
    if isempty(texto) && c < 0
      texto = ['-' cuerpo];
    elseif isempty(texto)
      texto = cuerpo;
    elseif c < 0
      texto = [texto ' - ' cuerpo];
    else
      texto = [texto ' + ' cuerpo];
    end
  end
  if isempty(texto)
    texto = '0';
  end
end

function texto = numero(x)
  % Número con 4 cifras significativas, apto para una fórmula KaTeX (potencias de 10 como «\times 10^{n}»).
  if abs(x) < 1e-12
    texto = '0';
    return
  end
  texto = sprintf('%.4g', x);
  k = find(texto == 'e', 1);
  if ~isempty(k)
    texto = [texto(1:k - 1) '\times 10^{' sprintf('%d', str2double(texto(k + 1:end))) '}'];
  end
end

function texto = edo(variable, a1, a0, derecha)
  % Ecuación diferencial d^2x/dt^2 + a1*dx/dt + a0*x = derecha, en KaTeX y entre signos de dólar.
  terminos = {1, ['\frac{d^2' variable '}{dt^2}']; a1, ['\frac{d' variable '}{dt}']; a0, variable};
  texto = ['$' suma(terminos, 0) ' = ' derecha '$'];
end
