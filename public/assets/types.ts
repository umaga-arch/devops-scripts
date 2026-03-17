// types.ts

export type Environment = 'dev' | 'stg' | 'prod';

export type Script = {
  name: string;
  description: string;
  run: () => Promise<void>;
};

export type Config = {
  environment: Environment;
  scripts: Script[];
};