export interface UploadBodyRequest {
  image: string; // String em Base64 (ex: "iVBORw0KGgoAAAANS...")
  filename?: string;
  contentType?: string;
}

export interface UploadResponse {
  success: boolean;
  url?: string;
  error?: string;
}