function problema_de_practica_8_14()
  % Problema de práctica 8.14 (Alexander y Sadiku, 3.ª ed., sección 8.10, p. 351): el dual de dos mallas.
  % Original: 50 mA; 3 F en serie con 10 ohm (mallas 1 y 2); 4 H (malla 2).
  % Respuesta del libro: el circuito de la figura 8.47.
  Is = 50e-3;  C = 3;  R = 10;  L = 4;
  Vd = Is;  Ld = C;  Rd = 1 / R;  Cd = L;
  imprimir({'fuente de tensión [mV]', Vd * 1e3; 'inductor [H]', Ld; 'resistor [Ω]', Rd; 'capacitor [F]', Cd; ...
            'α del original [Np/s]', R / (2 * L); 'α del dual [Np/s]', 1 / (2 * Rd * Cd); ...
            'ω0 del original [rad/s]', 1 / sqrt(L * C); 'ω0 del dual [rad/s]', 1 / sqrt(Ld * Cd); ...
            'iL(∞) del original [mA]', Is * 1e3; 'vC(∞) del dual [mV]', Vd * 1e3});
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
